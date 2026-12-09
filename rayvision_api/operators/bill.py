"""Interface to operate on the task."""

from rayvision_api.exception import RayvisionError


class BillOperator(object):
    """Operations related to user bills"""

    def __init__(self, connect):
        """Initialize instance.

        Args:
            connect (rayvision_api.api.connect.Connect): The connect instance.
        """
        self._connect = connect

    def get_user_bill_details(self, start_time, end_time, user_id=None, platform=None, project_id=None, project_name='', submit_user_name='', user_name='', company='', task_ids=[], page_num=None, page_size=None):
        """
        Query user consumption bill details in pages

        Args:
            startTime (int): Billing period start time, millisecond timestamp.
            endTime (int): Billing period end time, millisecond timestamp, must be greater than or equal to startTime.
            userId (int, optional): The user ID to query, only supports users within the permission scope of the current account
                                    (current account, main account, sub-account, DingTalk sub-account).
            platform (int, optional): Platform number, queries all platforms by default if not provided.
            projectId (int, optional): Project ID.
            projectName (str, optional): Project name, exact match.
            submitUserName (str, optional): Submitter account.
            userName (str, optional): Consumer account.
            company (str, optional): Company name, fuzzy match.
            taskIds (list, optional): List of task IDs.
            pageNum (int, optional): Page number, starting from 1, default is 1.
            pageSize (int, optional): Number of items per page, default is 20, maximum is 500.
        """
        data = {
            "startTime": start_time,
            "endTime": end_time
        }
        if user_id:
            data['userId'] = user_id
        if platform:
            data['platform'] = platform
        if project_id:
            data['projectId'] = project_id
        if project_name:
            data['projectName'] = project_name
        if submit_user_name:
            data['submitUserName'] = submit_user_name
        if user_name:
            data['userName'] = user_name
        if company:
            data['company'] = company
        if task_ids:
            data['taskIds'] = task_ids
        if page_num:
            data['pageNum'] = page_num
        if page_size:
            data['pageSize'] = page_size
        return self._connect.post(self._connect.url.getUserBillDetails, data)

    def get_user_bill_total_consume(self, start_time, end_time, user_id=None, platform=None, project_id=None, project_name='', submit_user_name='', user_name='', company='', task_ids=[]):
        """
        Summarize the amount of each payment method based on query criteria

        Args:
            startTime (int): Billing period start time, millisecond timestamp.
            endTime (int): Billing period end time, millisecond timestamp,
            must be greater than or equal to startTime.
            userId (int, optional): The user ID to query, only supports users within the permission scope of the current account
                                    (current account, main account, sub-account, DingTalk sub-account).
            platform (int, optional): Platform number, queries all platforms by default if not provided.
            projectId (int, optional): Project ID.
            projectName (str, optional): Project name, exact match.
            submitUserName (str, optional): Submitter account.
            userName (str, optional): Consumer account.
            company (str, optional): Company name, fuzzy match.
            taskIds (list, optional): List of task IDs.
        """
        data = {
            "startTime": start_time,
            "endTime": end_time
        }
        if user_id:
            data['userId'] = user_id
        if platform:
            data['platform'] = platform
        if project_id:
            data['projectId'] = project_id
        if project_name:
            data['projectName'] = project_name
        if submit_user_name:
            data['submitUserName'] = submit_user_name
        if user_name:
            data['userName'] = user_name
        if company:
            data['company'] = company
        if task_ids:
            data['taskIds'] = task_ids
        return self._connect.post(self._connect.url.getUserBillTotalConsume, data)

    def loading_project_name(self):
        """
        Query the projects visible to the current account
        The main account returns its own and sub-account projects; a sub-account returns its own projects and the projects shared by the main account.
        """
        return self._connect.post(self._connect.url.loadingProjectName, validator=False)

    def loading_user_name(self):
        """
        Query the users visible to the current account (bill filtering drop-down)
        """
        return self._connect.post(self._connect.url.loadingUserName, validator=False)

    def get_platform_status(self, zone=None):
        """
        Query the submission/display status of the platform and the current account
        """
        data = {}
        if zone:
            data['zone'] = zone
        return self._connect.post(self._connect.url.getPlatformStatus, data)